package com.example.instagramaistudio.ui.main

import android.content.Context
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.example.instagramaistudio.data.InstagramApiClient
import com.example.instagramaistudio.data.ProfileStatsData
import com.example.instagramaistudio.data.ScheduledItemData
import com.example.instagramaistudio.data.ServerStatusData
import com.example.instagramaistudio.util.NotificationHelper
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch

data class InstagramStudioUiState(
    val status: ServerStatusData = ServerStatusData(),
    val stats: ProfileStatsData = ProfileStatsData(),
    val queue: List<ScheduledItemData> = emptyList(),
    val serverLogs: List<String> = emptyList(),
    val isRefreshing: Boolean = false,
    val isActionLoading: Boolean = false,
    val actionMessage: String? = null,
    val isError: Boolean = false,
    val selectedTab: Int = 0, // 0 = Native Studio, 1 = Web Cloud Dashboard
    val useVoiceover: Boolean = true,
    val voiceGender: String = "female",
    val showLoginDialog: Boolean = false,
    val isLoginLoading: Boolean = false,
    val loginMessage: String? = null,
    val loginNeeds2FA: Boolean = false
)

class MainScreenViewModel(
    private val client: InstagramApiClient = InstagramApiClient()
) : ViewModel() {

    private val _uiState = MutableStateFlow(InstagramStudioUiState())
    val uiState: StateFlow<InstagramStudioUiState> = _uiState.asStateFlow()

    init {
        refreshAll()
    }

    fun selectTab(index: Int) {
        _uiState.update { it.copy(selectedTab = index) }
    }

    fun refreshAll() {
        viewModelScope.launch {
            _uiState.update { it.copy(isRefreshing = true) }
            val statusRes = client.getStatus()
            val statsRes = client.getProfileStats()
            val queueRes = client.getScheduledList()
            val logsRes = client.getLogs()

            _uiState.update { current ->
                current.copy(
                    status = statusRes.getOrDefault(current.status),
                    stats = statsRes.getOrDefault(current.stats),
                    queue = queueRes.getOrDefault(current.queue),
                    serverLogs = logsRes.getOrDefault(current.serverLogs),
                    isRefreshing = false
                )
            }
        }
    }

    fun setVoiceover(enabled: Boolean) {
        _uiState.update { it.copy(useVoiceover = enabled) }
    }

    fun setVoiceGender(gender: String) {
        _uiState.update { it.copy(voiceGender = gender) }
    }

    fun triggerReelNow() {
        viewModelScope.launch {
            val isVoice = _uiState.value.useVoiceover
            val voice = _uiState.value.voiceGender
            val voiceLabel = if (voice == "female") "Swara Female" else "Madhur Male"
            _uiState.update { it.copy(isActionLoading = true, actionMessage = "Rendering & uploading Reel (${if (isVoice) "$voiceLabel Shayar Voice + BGM" else "BGM Only"})...") }
            val res = client.triggerReel(useVoiceover = isVoice, voice = voice)
            res.onSuccess { msg ->
                _uiState.update { it.copy(isActionLoading = false, actionMessage = "🎉 Reel triggered! Live in ~25s.", isError = false) }
                refreshAll()
            }.onFailure { err ->
                _uiState.update { it.copy(isActionLoading = false, actionMessage = "Error: ${err.message}", isError = true) }
            }
        }
    }

    fun triggerPostNow() {
        viewModelScope.launch {
            _uiState.update { it.copy(isActionLoading = true, actionMessage = "Designing 3-slide swipeable Carousel & uploading...") }
            val res = client.triggerPost()
            res.onSuccess { msg ->
                _uiState.update { it.copy(isActionLoading = false, actionMessage = "🎉 3-Slide Carousel triggered! Live in ~15s.", isError = false) }
                refreshAll()
            }.onFailure { err ->
                _uiState.update { it.copy(isActionLoading = false, actionMessage = "Error: ${err.message}", isError = true) }
            }
        }
    }

    fun generateShayari(topic: String, onResult: (hook: String, quote: String) -> Unit) {
        viewModelScope.launch {
            _uiState.update { it.copy(actionMessage = "✨ AI Generating $topic shayari...", isError = false) }
            val res = client.generateShayari(topic)
            res.onSuccess { data ->
                _uiState.update { it.copy(actionMessage = "✨ Generated ${data.category} shayari!", isError = false) }
                onResult(data.hook, data.quote)
            }.onFailure { err ->
                _uiState.update { it.copy(actionMessage = "Error: ${err.message}", isError = true) }
            }
        }
    }

    fun publishCustom(isReel: Boolean, hook: String?, quote: String) {
        if (quote.isBlank()) {
            _uiState.update { it.copy(actionMessage = "Please enter a shayari/quote first!", isError = true) }
            return
        }
        viewModelScope.launch {
            val isVoice = _uiState.value.useVoiceover
            val voice = _uiState.value.voiceGender
            _uiState.update { it.copy(isActionLoading = true, actionMessage = "Publishing custom ${if (isReel) "Reel" else "Post"}...") }
            val res = if (isReel) client.triggerReel(hook, quote, useVoiceover = isVoice, voice = voice) else client.triggerPost(quote)
            res.onSuccess {
                _uiState.update { it.copy(isActionLoading = false, actionMessage = "🎉 Custom content sent to Instagram!", isError = false) }
                refreshAll()
            }.onFailure { err ->
                _uiState.update { it.copy(isActionLoading = false, actionMessage = "Error: ${err.message}", isError = true) }
            }
        }
    }

    fun scheduleItem(mediaType: String, scheduledTime: String, hook: String?, quote: String?) {
        if (scheduledTime.isBlank()) {
            _uiState.update { it.copy(actionMessage = "Please select target date and time (IST)!", isError = true) }
            return
        }
        viewModelScope.launch {
            val isVoice = _uiState.value.useVoiceover
            _uiState.update { it.copy(isActionLoading = true, actionMessage = "Scheduling $mediaType...") }
            val res = client.schedulePost(mediaType, scheduledTime, hook, quote, useVoiceover = if (mediaType == "reel") isVoice else false)
            res.onSuccess { msg ->
                _uiState.update { it.copy(isActionLoading = false, actionMessage = "🎉 $msg", isError = false) }
                refreshAll()
            }.onFailure { err ->
                _uiState.update { it.copy(isActionLoading = false, actionMessage = "Schedule Error: ${err.message}", isError = true) }
            }
        }
    }

    fun cancelScheduled(id: Int) {
        viewModelScope.launch {
            val res = client.deleteScheduledItem(id)
            res.onSuccess { msg ->
                _uiState.update { it.copy(actionMessage = "Cancelled post #$id", isError = false) }
                refreshAll()
            }.onFailure { err ->
                _uiState.update { it.copy(actionMessage = "Error: ${err.message}", isError = true) }
            }
        }
    }

    fun triggerGrowthScan() {
        viewModelScope.launch {
            _uiState.update { it.copy(actionMessage = "🚀 Scanning recent comments & DMs...", isError = false) }
            val res = client.triggerGrowthScan()
            res.onSuccess { msg ->
                _uiState.update { it.copy(actionMessage = "🎉 $msg", isError = false) }
            }.onFailure { err ->
                _uiState.update { it.copy(actionMessage = "Scan Error: ${err.message}", isError = true) }
            }
        }
    }

    fun testPushNotification(context: Context) {
        viewModelScope.launch {
            _uiState.update { it.copy(actionMessage = "🔔 Testing push notification...", isError = false) }
            // Trigger server push
            client.testNotification()
            // Also trigger local rich heads-up notification immediately on phone
            NotificationHelper.showNotification(
                context = context,
                title = "🔔 Instagram AI Studio Alert",
                message = "Push alerts are active! You will be notified instantly whenever a new Reel or Post is uploaded.",
                targetUrl = "https://instagram.com/stanger.man69"
            )
            _uiState.update { it.copy(actionMessage = "🔔 Push alert sent to your phone notification tray!", isError = false) }
        }
    }

    fun openLoginDialog() {
        _uiState.update { it.copy(showLoginDialog = true, loginMessage = null, loginNeeds2FA = false) }
    }

    fun closeLoginDialog() {
        _uiState.update { it.copy(showLoginDialog = false, isLoginLoading = false, loginMessage = null) }
    }

    fun submitInstagramLogin(username: String, password: String, twoFactorCode: String, sessionId: String) {
        viewModelScope.launch {
            _uiState.update { it.copy(isLoginLoading = true, loginMessage = null) }
            val res = client.loginInstagram(
                username = username,
                password = password,
                verificationCode = twoFactorCode,
                sessionId = sessionId
            )
            res.onSuccess { data ->
                when (data.status) {
                    "success" -> {
                        _uiState.update {
                            it.copy(
                                isLoginLoading = false,
                                showLoginDialog = false,
                                loginNeeds2FA = false,
                                actionMessage = "🎉 ${data.message}",
                                isError = false
                            )
                        }
                        refreshAll()
                    }
                    "2fa_required" -> {
                        _uiState.update {
                            it.copy(
                                isLoginLoading = false,
                                loginNeeds2FA = true,
                                loginMessage = data.message
                            )
                        }
                    }
                    else -> {
                        _uiState.update {
                            it.copy(
                                isLoginLoading = false,
                                loginMessage = data.message
                            )
                        }
                    }
                }
            }.onFailure { err ->
                _uiState.update {
                    it.copy(
                        isLoginLoading = false,
                        loginMessage = "Network Error: ${err.message}"
                    )
                }
            }
        }
    }

    fun clearMessage() {
        _uiState.update { it.copy(actionMessage = null) }
    }
}
